ARG APP_VERSION=latest
ARG REGISTRY=docker.io

FROM ${REGISTRY}/zensical/zensical:0.0.64@sha256:bb1d128d8531e3b7ff0677888a8d0351c4f1e4bd1c021f1e67f5ca4b1334b505 AS build

ARG APP_VERSION

WORKDIR /docs

COPY . .
RUN zensical build

ENV HOST=0.0.0.0
ENV PORT=8000

LABEL version=$APP_VERSION
LABEL description="Zensical based personal documentation site"

EXPOSE $PORT
