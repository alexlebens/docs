ARG APP_VERSION=latest
ARG REGISTRY=docker.io

FROM ${REGISTRY}/zensical/zensical:0.0.70@sha256:873d44bd9c805cbd0b4cad616296dd5cc5c3422829ea328ddcd9e92f564a1a4b AS build

ARG APP_VERSION

WORKDIR /docs

COPY . .
RUN zensical build && chown -R 1000:1000 /docs

ENV HOST=0.0.0.0
ENV PORT=8000

LABEL version=$APP_VERSION
LABEL description="Zensical based personal documentation site"

EXPOSE $PORT
