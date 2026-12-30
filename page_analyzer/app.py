from contextlib import asynccontextmanager
from pathlib import Path
from typing import Annotated

from fastapi import Depends, FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlmodel import desc, select
from sqlmodel.ext.asyncio.session import AsyncSession
from starlette.middleware.sessions import SessionMiddleware

from page_analyzer.db import engine, get_session
from page_analyzer.flash import flash, get_flashed_messages
from page_analyzer.models import Url
from page_analyzer.settings import settings
from page_analyzer.urls import is_valid_url, normalize_url

BASE_DIR = Path(__file__).parent
SessionDep = Annotated[AsyncSession, Depends(get_session)]


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await engine.dispose()


def messages_context(request: Request) -> dict:
    return {"messages": get_flashed_messages(request)}


app = FastAPI(lifespan=lifespan)
app.add_middleware(SessionMiddleware, secret_key=settings.secret_key)
app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static", check_dir=False),
    name="static",
)
templates = Jinja2Templates(
    directory=BASE_DIR / "templates",
    context_processors=[messages_context],
)


@app.get("/", response_class=HTMLResponse, name="index")
async def index(request: Request):
    return templates.TemplateResponse(request, "index.html")


@app.post("/urls", name="urls_create")
async def urls_create(
    request: Request,
    session: SessionDep,
    # Значение по умолчанию нужно, чтобы пустая строка дошла до нашей проверки.
    url: Annotated[str, Form()] = "",
):
    if not is_valid_url(url):
        flash(request, "Некорректный URL", "danger")
        return templates.TemplateResponse(
            request, "index.html", {"url": url}, status_code=422
        )

    name = normalize_url(url)
    result = await session.exec(select(Url).where(Url.name == name))
    record = result.first()

    if record:
        flash(request, "Страница уже существует", "info")
    else:
        record = Url(name=name)
        session.add(record)
        await session.commit()
        flash(request, "Страница успешно добавлена", "success")

    return RedirectResponse(
        app.url_path_for("urls_show", url_id=record.id),
        status_code=303,
    )


@app.get("/urls", response_class=HTMLResponse, name="urls_index")
async def urls_index(request: Request, session: SessionDep):
    query = select(Url).order_by(desc(Url.created_at), desc(Url.id))
    records = (await session.exec(query)).all()
    return templates.TemplateResponse(
        request, "urls/index.html", {"urls": records}
    )


@app.get("/urls/{url_id}", response_class=HTMLResponse, name="urls_show")
async def urls_show(request: Request, url_id: int, session: SessionDep):
    record = await session.get(Url, url_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Страница не найдена")
    return templates.TemplateResponse(
        request, "urls/show.html", {"url": record}
    )