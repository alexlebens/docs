ARG APP_VERSION=latest
ARG REGISTRY=docker.io

FROM ${REGISTRY}/zensical/zensical:0.0.71@sha256:d5f00b45c10f492207489236ff39dbc29a31c066eeefd2a30cab4e91c050520a AS build

ARG APP_VERSION

WORKDIR /docs

COPY . .
RUN zensical build && chown -R 1000:1000 /docs

ENV HOST=0.0.0.0
ENV PORT=8000

LABEL version=$APP_VERSION
LABEL description="Zensical based personal documentation site"

EXPOSE $PORT
