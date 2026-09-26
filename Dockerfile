ARG APP_VERSION=latest
ARG REGISTRY=docker.io

FROM ${REGISTRY}/zensical/zensical:0.0.65@sha256:c4a0fefd211293f6e78738219aa8e3878ec7383efa43937358c6b1476635926f AS build

ARG APP_VERSION

WORKDIR /docs

COPY . .
RUN zensical build

ENV HOST=0.0.0.0
ENV PORT=8000

LABEL version=$APP_VERSION
LABEL description="Zensical based personal documentation site"

EXPOSE $PORT
