ARG APP_VERSION=latest
ARG REGISTRY=docker.io

FROM ${REGISTRY}/zensical/zensical:0.0.74@sha256:320359ae80b496e613a6d03162dbbae388c40dc02033f768612b7a9c449e1faf AS build

ARG APP_VERSION

WORKDIR /docs

COPY . .
RUN zensical build && chown -R 1000:1000 /docs

ENV HOST=0.0.0.0
ENV PORT=8000

LABEL version=$APP_VERSION
LABEL description="Zensical based personal documentation site"

EXPOSE $PORT
