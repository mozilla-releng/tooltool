FROM ghcr.io/astral-sh/uv:0.13.10@sha256:a3ea1357342c1a4bf9a0c53a3deb1b55379aefa037338d8113d5771efa01774f as uv
FROM python:3.15@sha256:e4bc83a3314d078d651f06c8440e9a03ba892ee2f6577437f174abd8731fb343

COPY --from=uv /uv /bin

RUN groupadd --gid 10001 app && \
    useradd -g app --uid 10001 --shell /usr/sbin/nologin --create-home --home-dir /app app

RUN apt-get update \
 && ln -s /app/docker.d/healthcheck /bin/healthcheck

ENV APP_SETTINGS /app/settings.py
ENV FLASK_APP tooltool_api.flask:app
ENV WEB_CONCURRENCY=3

ENV PATH="/app/.venv/bin:${PATH}"

# This build argument lets us share the Dockerfile between docker compose and image_builder
ARG SRC=topsrcdir

# Include only what's needed, rather than all of api/, to avoid picking up
# local state such as api/.venv (taskgraph has no exclude mechanism).
# %include api/pyproject.toml
COPY ${SRC}/api/pyproject.toml /app/pyproject.toml
# %include api/uv.lock
COPY ${SRC}/api/uv.lock /app/uv.lock
# %include api/settings.py
COPY ${SRC}/api/settings.py /app/settings.py
# %include api/docker.d
COPY ${SRC}/api/docker.d/ /app/docker.d/
# %include api/src
COPY ${SRC}/api/src/ /app/src/

RUN chown -R app:app /app

USER app
WORKDIR /app

ARG FRONTEND_CONFIG
RUN cp /app/src/tooltool_api/static/${FRONTEND_CONFIG} /app/src/tooltool_api/static/config.mjs

RUN /bin/uv sync --no-dev --locked

CMD ["/app/docker.d/run.sh"]
